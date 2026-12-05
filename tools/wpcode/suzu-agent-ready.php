<?php
/**
 * Suzu Agent-Ready (WPCode PHP snippet, "Run everywhere") — 5 Dec 2026
 *
 * 1) robots.txt: adds "Content-Signal: search=yes, ai-input=yes, ai-train=no" to the "User-agent: *" group.
 * 2) Public, read-only MCP server (Streamable HTTP, stateless JSON responses) at
 *    https://suzutravels.com/wp-json/suzu/v1/mcp
 *    Tools: search_tour_packages, get_trip_details, search_site, get_contact_and_booking_info.
 *    Data: trips from the static homepage (#nz-data in public_html/index.html) and
 *    public_html/suzu-nz-trips.json, so it follows every homepage release automatically.
 *    No writes, no personal data, no leads.
 */
if ( ! defined( 'ABSPATH' ) ) { return; }

/* ---------- 1) Content Signals in robots.txt ---------- */
add_filter( 'robots_txt', function ( $out ) {
	if ( stripos( $out, 'Content-Signal:' ) !== false ) { return $out; }
	$sig  = 'Content-Signal: search=yes, ai-input=yes, ai-train=no';
	$note = "# Content signals (https://contentsignals.org/): search=yes lets search engines index and link to us,\n"
	      . "# ai-input=yes lets AI assistants use our pages to answer questions, ai-train=no asks that our content is not used to train models.\n";
	if ( preg_match( '/^User-agent:\s*\*\s*$/mi', $out ) ) {
		$out = preg_replace( '/^(User-agent:\s*\*\s*)$/mi', "$1\n" . $sig, $out, 1 );
	} else {
		$out = "User-agent: *\n" . $sig . "\nAllow: /\n\n" . $out;
	}
	return $note . $out;
}, 999999 );

/* ---------- 2) MCP server ---------- */
if ( ! function_exists( 'suzu_mcp_trips' ) ) {
	function suzu_mcp_trips() {
		$f = ABSPATH . 'index.html';
		if ( ! is_readable( $f ) ) { return array(); }
		$key = 'suzu_mcp_trips_' . filemtime( $f );
		$c   = get_transient( $key );
		if ( is_array( $c ) ) { return $c; }
		$html = file_get_contents( $f );
		$trips = array();
		if ( preg_match( '#<script type="application/json" id="nz-data">(.*?)</script>#s', $html, $m ) ) {
			$d = json_decode( $m[1], true );
			if ( is_array( $d ) && ! empty( $d['trips'] ) ) { $trips = $d['trips']; }
		}
		set_transient( $key, $trips, DAY_IN_SECONDS );
		return $trips;
	}
	function suzu_mcp_text( $data, $err = false ) {
		return array(
			'content' => array( array( 'type' => 'text', 'text' => is_string( $data ) ? $data : wp_json_encode( $data, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES ) ) ),
			'isError' => $err,
		);
	}
	function suzu_mcp_tools() {
		$ro = array( 'readOnlyHint' => true, 'openWorldHint' => false );
		return array(
			array(
				'name'        => 'search_tour_packages',
				'title'       => 'Search tour packages',
				'description' => 'Search Suzu Travels tour packages in India (Himachal, Kashmir, Ladakh, Uttarakhand, Rajasthan, Goa, Kerala, pilgrimage). Returns title, days/nights, start city, starting price per person in INR, best season and page URL.',
				'inputSchema' => array(
					'type'       => 'object',
					'properties' => array(
						'destination'   => array( 'type' => 'string', 'description' => 'Region or place, e.g. himachal, manali, kashmir, ladakh, goa, char dham' ),
						'max_price_inr' => array( 'type' => 'number', 'description' => 'Highest starting price per person in INR' ),
						'days'          => array( 'type' => 'number', 'description' => 'Preferred trip length in days (matches +/- 1)' ),
						'start_city'    => array( 'type' => 'string', 'description' => 'Departure city, e.g. Delhi, Chandigarh' ),
						'theme'         => array( 'type' => 'string', 'description' => 'family, couple, honeymoon, snow, adventure, pilgrimage, heritage, beach, wildlife, offbeat, women, biking' ),
						'limit'         => array( 'type' => 'number', 'description' => 'Max results, default 8, max 30' ),
					),
				),
				'annotations' => $ro,
			),
			array(
				'name'        => 'get_trip_details',
				'title'       => 'Get trip details',
				'description' => 'Day-by-day itinerary, highlights, inclusions and exclusions of one Suzu Travels package. Use a slug returned by search_tour_packages.',
				'inputSchema' => array(
					'type'       => 'object',
					'properties' => array( 'slug' => array( 'type' => 'string', 'description' => 'Package slug from search_tour_packages' ) ),
					'required'   => array( 'slug' ),
				),
				'annotations' => $ro,
			),
			array(
				'name'        => 'search_site',
				'title'       => 'Search suzutravels.com',
				'description' => 'Full-text search of suzutravels.com travel guides and pages (weather, best time to visit, trip cost, itineraries, permits, taxi routes, temples). Returns titles, URLs and short excerpts.',
				'inputSchema' => array(
					'type'       => 'object',
					'properties' => array(
						'query' => array( 'type' => 'string', 'description' => 'What to look for, e.g. "Spiti in winter", "Delhi to Manali taxi"' ),
						'limit' => array( 'type' => 'number', 'description' => 'Max results, default 8, max 20' ),
					),
					'required'   => array( 'query' ),
				),
				'annotations' => $ro,
			),
			array(
				'name'        => 'get_contact_and_booking_info',
				'title'       => 'Contact and booking info',
				'description' => 'Suzu Travels phone/WhatsApp, email, office address, hours, registration, how booking and payment work, and links to policies and the online trip planner.',
				'inputSchema' => array( 'type' => 'object', 'properties' => new stdClass() ),
				'annotations' => $ro,
			),
		);
	}
	function suzu_mcp_call( $name, $a ) {
		$a = is_array( $a ) ? $a : array();
		$lc = function ( $x ) { return strtolower( (string) $x ); };
		if ( 'search_tour_packages' === $name ) {
			$q = $lc( $a['destination'] ?? '' );
			$r = array();
			foreach ( suzu_mcp_trips() as $t ) {
				$hay = $lc( ( $t['region'] ?? '' ) . ' ' . ( $t['regionName'] ?? '' ) . ' ' . ( $t['title'] ?? '' ) . ' ' . implode( ' ', (array) ( $t['route'] ?? array() ) ) );
				if ( $q && false === strpos( $hay, $q ) ) { continue; }
				$p = (int) ( $t['price'] ?? 0 );
				if ( ! empty( $a['max_price_inr'] ) && ( ! $p || $p > (float) $a['max_price_inr'] ) ) { continue; }
				if ( ! empty( $a['days'] ) && abs( (int) $t['days'] - (int) $a['days'] ) > 1 ) { continue; }
				if ( ! empty( $a['start_city'] ) && false === strpos( $lc( $t['start'] ?? '' ), $lc( $a['start_city'] ) ) ) { continue; }
				if ( ! empty( $a['theme'] ) && ! in_array( $lc( $a['theme'] ), (array) ( $t['themes'] ?? array() ), true ) ) { continue; }
				$r[] = $t;
			}
			usort( $r, function ( $x, $y ) { return ( $x['price'] ?: 9e9 ) <=> ( $y['price'] ?: 9e9 ); } );
			$lim = min( 30, max( 1, (int) ( $a['limit'] ?? 8 ) ) );
			$out = array();
			foreach ( array_slice( $r, 0, $lim ) as $t ) {
				$out[] = array(
					'slug' => $t['slug'], 'title' => $t['title'], 'days' => $t['days'], 'nights' => $t['nights'],
					'start' => $t['start'], 'price_from_inr' => $t['price'] ?: 'on request', 'region' => $t['regionName'],
					'route' => $t['route'] ?? array(), 'best_season' => $t['season'] ?? '', 'url' => $t['url'],
				);
			}
			return suzu_mcp_text( array( 'count' => count( $r ), 'currency' => 'INR',
				'price_note' => 'Starting price per person; final quote depends on dates, hotels and group size.',
				'results' => $out, 'enquire' => 'https://suzutravels.com/plan-your-trip/ or WhatsApp +91 70874 88961' ) );
		}
		if ( 'get_trip_details' === $name ) {
			$slug = (string) ( $a['slug'] ?? '' );
			foreach ( suzu_mcp_trips() as $t ) {
				if ( $t['slug'] !== $slug ) { continue; }
				$d = array();
				$f = ABSPATH . 'suzu-nz-trips.json';
				if ( is_readable( $f ) ) {
					$all = json_decode( file_get_contents( $f ), true );
					$d   = $all[ $slug ] ?? array();
				}
				return suzu_mcp_text( array(
					'title' => $t['title'], 'days' => $t['days'], 'nights' => $t['nights'], 'start' => $t['start'],
					'price_from_inr' => $t['price'] ?: 'on request', 'url' => $t['url'], 'summary' => $d['blurb'] ?? '',
					'itinerary' => $d['itin'] ?? array(), 'highlights' => $d['hl'] ?? array(),
					'included' => $d['inc'] ?? array(), 'excluded' => $d['exc'] ?? array(), 'note' => $t['note'] ?? '',
				) );
			}
			return suzu_mcp_text( 'No package with that slug. Call search_tour_packages first.', true );
		}
		if ( 'search_site' === $name ) {
			$q = sanitize_text_field( (string) ( $a['query'] ?? '' ) );
			if ( '' === $q ) { return suzu_mcp_text( 'query is required', true ); }
			$posts = get_posts( array(
				's' => $q, 'post_type' => array( 'post', 'page', 'suzu_package', 'product' ), 'post_status' => 'publish',
				'posts_per_page' => min( 20, max( 1, (int) ( $a['limit'] ?? 8 ) ) ), 'orderby' => 'relevance', 'order' => 'DESC', 'no_found_rows' => true, 'suppress_filters' => false,
			) );
			$out = array();
			foreach ( $posts as $p ) {
				$rb = get_post_meta( $p->ID, 'rank_math_robots', true );
				if ( is_array( $rb ) && in_array( 'noindex', $rb, true ) ) { continue; }
				$ex = get_post_meta( $p->ID, 'rank_math_description', true );
				if ( ! $ex ) { $ex = wp_trim_words( wp_strip_all_tags( strip_shortcodes( $p->post_content ) ), 30 ); }
				$out[] = array( 'title' => html_entity_decode( get_the_title( $p ), ENT_QUOTES ), 'url' => get_permalink( $p ), 'excerpt' => $ex,
					'updated' => get_the_modified_date( 'Y-m-d', $p ) );
			}
			return suzu_mcp_text( array( 'query' => $q, 'results' => $out ) );
		}
		if ( 'get_contact_and_booking_info' === $name ) {
			return suzu_mcp_text( array(
				'company' => 'Suzu Travels — Destination Management Company (DMC), founded 2019',
				'phone_whatsapp' => '+91 70874 88961', 'email' => 'info@suzutravels.com', 'hours' => '09:00-20:00 IST, every day',
				'address' => 'NH-103, Shimla Dharamshala Highway, Ghumarwin, Bilaspur, Himachal Pradesh 174021, India',
				'registration' => 'HP Tourism DTO-MND-11-243/2022; GST registered',
				'booking' => 'Every trip is customised. An advance confirms the booking and the balance is paid before the trip starts. Online payment via Razorpay (cards, UPI, international cards) or bank transfer/UPI.',
				'plan_online' => 'https://suzutravels.com/plan-your-trip/',
				'policies' => array( 'https://suzutravels.com/terms-and-conditions/', 'https://suzutravels.com/cancellation-and-refund-policy/', 'https://suzutravels.com/privacy-policy/' ),
				'markdown_homepage' => 'https://suzutravels.com/index.md', 'llms_txt' => 'https://suzutravels.com/llms.txt',
			) );
		}
		return null;
	}
	function suzu_mcp_handle( $msg ) {
		if ( ! is_array( $msg ) || ( $msg['jsonrpc'] ?? '' ) !== '2.0' || empty( $msg['method'] ) ) {
			return array( 'jsonrpc' => '2.0', 'id' => null, 'error' => array( 'code' => -32600, 'message' => 'Invalid Request' ) );
		}
		$has_id = array_key_exists( 'id', $msg );
		$id     = $has_id ? $msg['id'] : null;
		$m      = $msg['method'];
		$p      = isset( $msg['params'] ) && is_array( $msg['params'] ) ? $msg['params'] : array();
		if ( ! $has_id ) { return null; } // notification (e.g. notifications/initialized)
		$ok = function ( $r ) use ( $id ) { return array( 'jsonrpc' => '2.0', 'id' => $id, 'result' => $r ); };
		switch ( $m ) {
			case 'initialize':
				$sup = array( '2025-11-25', '2025-06-18', '2025-03-26', '2024-11-05' );
				$pv  = in_array( $p['protocolVersion'] ?? '', $sup, true ) ? $p['protocolVersion'] : '2025-06-18';
				return $ok( array(
					'protocolVersion' => $pv,
					'capabilities'    => array( 'tools' => array( 'listChanged' => false ) ),
					'serverInfo'      => array( 'name' => 'suzutravels', 'title' => 'Suzu Travels', 'version' => '1.0.0', 'websiteUrl' => 'https://suzutravels.com/' ),
					'instructions'    => 'Read-only access to Suzu Travels (India tour operator/DMC). Use search_tour_packages then get_trip_details for packages with INR starting prices; search_site for travel guides; get_contact_and_booking_info to book (via WhatsApp/phone or the online planner).',
				) );
			case 'ping':
				return $ok( new stdClass() );
			case 'tools/list':
				return $ok( array( 'tools' => suzu_mcp_tools() ) );
			case 'tools/call':
				$r = suzu_mcp_call( (string) ( $p['name'] ?? '' ), $p['arguments'] ?? array() );
				if ( null === $r ) {
					return array( 'jsonrpc' => '2.0', 'id' => $id, 'error' => array( 'code' => -32602, 'message' => 'Unknown tool' ) );
				}
				return $ok( $r );
			case 'resources/list':
				return $ok( array( 'resources' => array() ) );
			case 'prompts/list':
				return $ok( array( 'prompts' => array() ) );
		}
		return array( 'jsonrpc' => '2.0', 'id' => $id, 'error' => array( 'code' => -32601, 'message' => 'Method not found' ) );
	}
}

add_action( 'rest_api_init', function () {
	register_rest_route( 'suzu/v1', '/mcp', array(
		array(
			'methods'             => 'POST',
			'permission_callback' => '__return_true',
			'callback'            => function ( WP_REST_Request $req ) {
				$body = json_decode( $req->get_body(), true );
				if ( null === $body ) {
					return new WP_REST_Response( array( 'jsonrpc' => '2.0', 'id' => null, 'error' => array( 'code' => -32700, 'message' => 'Parse error' ) ), 400 );
				}
				$batch = is_array( $body ) && array_keys( $body ) === range( 0, count( $body ) - 1 );
				$res   = array();
				foreach ( ( $batch ? $body : array( $body ) ) as $msg ) {
					$r = suzu_mcp_handle( $msg );
					if ( null !== $r ) { $res[] = $r; }
				}
				if ( ! $res ) { // only notifications
					status_header( 202 );
					header( 'Content-Length: 0' );
					exit;
				}
				$resp = new WP_REST_Response( $batch ? $res : $res[0], 200 );
				$resp->header( 'Cache-Control', 'no-store' );
				return $resp;
			},
		),
		array(
			'methods'             => 'GET',
			'permission_callback' => '__return_true',
			'callback'            => function () {
				return new WP_REST_Response( array(
					'name' => 'suzutravels', 'transport' => 'streamable-http (POST JSON-RPC 2.0 here; no SSE stream)',
					'card' => 'https://suzutravels.com/.well-known/mcp/server-card.json',
				), 405, array( 'Allow' => 'POST' ) );
			},
		),
	) );
} );

/* CORS for browser-based MCP clients on this route only */
add_filter( 'rest_pre_serve_request', function ( $served, $result, $request ) {
	if ( 0 === strpos( $request->get_route(), '/suzu/v1/mcp' ) ) {
		header( 'Access-Control-Allow-Origin: *' );
		header( 'Access-Control-Allow-Methods: POST, GET, OPTIONS' );
		header( 'Access-Control-Allow-Headers: Content-Type, Accept, Mcp-Session-Id, MCP-Protocol-Version' );
		header( 'Access-Control-Expose-Headers: Mcp-Session-Id' );
	}
	return $served;
}, 10, 3 );
