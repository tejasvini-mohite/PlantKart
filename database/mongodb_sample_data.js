/**
 * PlantKart MongoDB Database Initialization & Sample Data Script
 * Database: plantkart_nosql
 * Collection: plant_details
 * Academic Mini-Project: Advanced Database Technology (ADBT)
 */

// Switch / Create Database
db = db.getSiblingDB("plantkart_nosql");

// Drop existing collection to allow clean re-seed
db.plant_details.drop();

// -----------------------------------------------------------------------------
// 1. Create Collection & Indexes
// -----------------------------------------------------------------------------
db.createCollection("plant_details");

db.plant_details.createIndex({ "product_id": 1 }, { unique: true });
db.plant_details.createIndex({ "plant_type": 1 });
db.plant_details.createIndex({ "tags": 1 });
db.plant_details.createIndex({ "average_rating": -1 });

// -----------------------------------------------------------------------------
// 2. Insert 15 Rich Semi-Structured Documents with Polymorphic Fields & Embedded Reviews
// -----------------------------------------------------------------------------
db.plant_details.insertMany([
  {
    product_id: 101,
    description: "The Monstera Deliciosa, commonly called the Swiss Cheese Plant, is famous for its large glossy leaves with dramatic natural perforations and splits.",
    plant_type: "Indoor Foliage",
    sunlight: "Bright indirect sunlight; avoid direct harsh afternoon rays.",
    watering: "Water every 1-2 weeks; allow top 2 inches of soil to dry out between waterings.",
    soil_type: "Well-draining peat-based potting mix amended with perlite and orchid bark.",
    temperature: "18°C - 30°C (65°F - 85°F)",
    care_instructions: [
      "Wipe broad leaves periodically with a soft damp cloth to remove dust.",
      "Provide a sturdy coco-coir or moss pole as the plant climbs.",
      "Mist occasionally or place near a humidifier to maintain 60%+ humidity."
    ],
    tags: ["indoor", "air-purifying", "tropical", "statement-plant", "low-maintenance"],
    indoor_outdoor: "Indoor",
    pet_safe: false,
    difficulty_level: "Easy",
    flowering_season: "Rare when grown indoors",
    image_url: "/static/images/monstera.jpg",
    average_rating: 4.8,
    reviews: [
      {
        review_id: "rev_101_1",
        customer_id: 1,
        customer_name: "Aarav Sharma",
        rating: 5,
        comment: "Magnificent foliage! Arrived safely packed with vibrant green leaves and strong roots.",
        review_date: new Date("2026-08-02T16:00:00Z")
      },
      {
        review_id: "rev_101_2",
        customer_id: 9,
        customer_name: "Manish Kapoor",
        rating: 4.6,
        comment: "Grew a new fenestrated leaf within 3 weeks of potting. Highly recommended!",
        review_date: new Date("2026-08-10T14:30:00Z")
      }
    ]
  },
  {
    product_id: 102,
    description: "Snake Plant (Sansevieria Trifasciata / Dracaena Trifasciata) is an indestructible architectural houseplant that purifies indoor air and produces oxygen at night.",
    plant_type: "Air Purifying Succulent",
    sunlight: "Extremely adaptable; flourishes in bright light down to deep shade.",
    watering: "Water sparingly every 2-3 weeks; highly drought-tolerant, avoid overwatering.",
    soil_type: "Fast-draining cactus and succulent potting mix.",
    temperature: "15°C - 32°C",
    care_instructions: [
      "Never allow water to pool in the center rosette.",
      "Ideal for bedroom nightstands due to CAM oxygen release.",
      "Requires minimal feeding; fertilize lightly once in spring."
    ],
    tags: ["bedroom", "air-purifying", "indestructible", "low-light", "beginner-friendly"],
    indoor_outdoor: "Indoor",
    pet_safe: false,
    difficulty_level: "Beginner",
    image_url: "/static/images/snake_plant.jpg",
    average_rating: 4.9,
    reviews: [
      {
        review_id: "rev_102_1",
        customer_id: 2,
        customer_name: "Priya Patel",
        rating: 5,
        comment: "Survived a 2-week vacation without a drop of water! Super hardy.",
        review_date: new Date("2026-08-03T12:15:00Z")
      },
      {
        review_id: "rev_102_2",
        customer_id: 1,
        customer_name: "Aarav Sharma",
        rating: 4.8,
        comment: "Excellent air-cleaning quality. Placed two in our master bedroom.",
        review_date: new Date("2026-08-04T10:00:00Z")
      }
    ]
  },
  {
    product_id: 103,
    description: "Fiddle Leaf Fig (Ficus Lyrata) boasts large, violin-shaped waxy leaves on upright woody stems, creating an elegant interior focal point.",
    plant_type: "Indoor Tree",
    sunlight: "Bright, consistent filtered sunlight; loves sunny east-facing windows.",
    watering: "Water thoroughly when the top 50% of soil feels dry to the touch.",
    soil_type: "Rich, well-aerated organic potting soil with perlite.",
    temperature: "18°C - 27°C",
    care_instructions: [
      "Avoid moving the plant once acclimated to avoid leaf drop.",
      "Keep away from cold drafty air conditioners or heat vents.",
      "Rotate pot a quarter turn weekly for balanced vertical growth."
    ],
    tags: ["luxury", "statement-plant", "tree", "living-room", "interior-decor"],
    indoor_outdoor: "Indoor",
    pet_safe: false,
    difficulty_level: "Moderate",
    image_url: "/static/images/fiddle_leaf.jpg",
    average_rating: 4.5,
    reviews: [
      {
        review_id: "rev_103_1",
        customer_id: 3,
        customer_name: "Rohan Verma",
        rating: 4.5,
        comment: "Stunning look in my drawing room! Requires disciplined watering.",
        review_date: new Date("2026-08-05T17:00:00Z")
      }
    ]
  },
  {
    product_id: 104,
    description: "Peace Lily (Spathiphyllum) produces elegant white floral spathes above lush dark emerald foliage. One of NASA's top rated air-cleaning plants.",
    plant_type: "Flowering Indoor",
    sunlight: "Medium to low indirect light; thrives away from harsh sun.",
    watering: "Keep soil lightly moist; plant will visually 'droop' when thirsty and bounce back after watering.",
    soil_type: "Moisture-retentive, well-draining loamy potting soil.",
    temperature: "18°C - 26°C",
    care_instructions: [
      "Remove spent flower stalks at base to stimulate fresh blooms.",
      "Appreciates high humidity; mist leaves 2-3 times weekly.",
      "Use filtered water or allow tap water to sit overnight to avoid brown leaf tips."
    ],
    tags: ["flowering", "air-purifying", "low-light", "peace", "living-room"],
    indoor_outdoor: "Indoor",
    pet_safe: false,
    difficulty_level: "Easy",
    flowering_season: "Spring to Autumn (Re-blooms multiple times per year)",
    image_url: "/static/images/peace_lily.jpg",
    average_rating: 4.7,
    reviews: [
      {
        review_id: "rev_104_1",
        customer_id: 4,
        customer_name: "Ananya Iyer",
        rating: 5,
        comment: "Flowered within two weeks of receiving! Very expressive plant when it needs water.",
        review_date: new Date("2026-08-06T10:45:00Z")
      },
      {
        review_id: "rev_104_2",
        customer_id: 6,
        customer_name: "Sneha Mukherjee",
        rating: 4.4,
        comment: "Beautiful white blooms and very glossy green leaves.",
        review_date: new Date("2026-08-08T15:20:00Z")
      }
    ]
  },
  {
    product_id: 105,
    description: "Areca Palm (Dypsis Lutescens) is a feather palm with graceful arching frills that adds an airy tropical atmosphere while humidifying indoor air.",
    plant_type: "Tropical Palm",
    sunlight: "Bright indirect or dappled sunlight; partial shade outdoors.",
    watering: "Water regularly in summer, keeping soil consistently moist but never soggy.",
    soil_type: "Slightly acidic, peat-rich loamy soil with coarse sand.",
    temperature: "16°C - 28°C",
    care_instructions: [
      "Non-toxic and safe for homes with cats and dogs.",
      "Prune brown outer fronds at the base to keep foliage lush.",
      "Feed with slow-release micro-nutrient fertilizer during growing season."
    ],
    tags: ["pet-safe", "tropical", "palm", "air-purifying", "large-plant"],
    indoor_outdoor: "Both",
    pet_safe: true,
    difficulty_level: "Easy",
    image_url: "/static/images/areca_palm.jpg",
    average_rating: 4.6,
    reviews: [
      {
        review_id: "rev_105_1",
        customer_id: 8,
        customer_name: "Kavita Menon",
        rating: 4.6,
        comment: "Completely pet-safe! My Golden Retriever loves resting under its shade.",
        review_date: new Date("2026-08-09T18:00:00Z")
      }
    ]
  },
  {
    product_id: 106,
    description: "Golden Pothos (Epipremnum Aureum), commonly known as Money Plant or Devil's Ivy, features heart-shaped green leaves with golden variegation.",
    plant_type: "Trailing Vine",
    sunlight: "Low to bright indirect light; variegation is most prominent in bright spots.",
    watering: "Allow top 1-2 inches to dry between waterings. Very forgiving of lapses.",
    soil_type: "Standard all-purpose indoor potting mix.",
    temperature: "15°C - 30°C",
    care_instructions: [
      "Can be grown cascading from hanging planters or climbing a trellis.",
      "Propagates effortlessly from stem cuttings in a jar of water.",
      "Tolerates low humidity and office fluorescent lighting."
    ],
    tags: ["money-plant", "hanging-basket", "beginner-friendly", "fast-growing", "easy-propagation"],
    indoor_outdoor: "Indoor",
    pet_safe: false,
    difficulty_level: "Beginner",
    image_url: "/static/images/golden_pothos.jpg",
    average_rating: 5.0,
    reviews: [
      {
        review_id: "rev_106_1",
        customer_id: 5,
        customer_name: "Vikram Deshmukh",
        rating: 5,
        comment: "Trailing over 3 feet already! Fastest growing plant in my collection.",
        review_date: new Date("2026-08-07T11:00:00Z")
      }
    ]
  },
  {
    product_id: 107,
    description: "Jade Plant (Crassula Ovata) is a symbolic lucky succulent featuring thick, woody stems and fleshy jade-green oval leaves with reddish margins.",
    plant_type: "Succulent Shrub",
    sunlight: "Direct sunlight or at least 4-6 hours of bright bright sunlight daily.",
    watering: "Water thoroughly only when the soil has completely dried out.",
    soil_type: "Gritty succulent mix with pumice or coarse sand for rapid drainage.",
    temperature: "18°C - 28°C",
    care_instructions: [
      "Considered a symbol of prosperity and good fortune in Vastu and Feng Shui.",
      "Prune long branches to encourage a dense miniature bonsai tree shape.",
      "Reduce watering significantly during winter dormancy."
    ],
    tags: ["good-luck", "feng-shui", "succulent", "bonsai", "low-water"],
    indoor_outdoor: "Both",
    pet_safe: false,
    difficulty_level: "Easy",
    image_url: "/static/images/jade_plant.jpg",
    average_rating: 4.8,
    reviews: [
      {
        review_id: "rev_107_1",
        customer_id: 2,
        customer_name: "Priya Patel",
        rating: 4.8,
        comment: "Beautiful thick stem structure. Looks like a bonsai on my desk.",
        review_date: new Date("2026-08-04T13:40:00Z")
      }
    ]
  },
  {
    product_id: 108,
    description: "Aloe Vera is a revered medicinal succulent known for its soothing gel-filled serrated leaves, used for skin rejuvenation and burns.",
    plant_type: "Medicinal Succulent",
    sunlight: "Bright direct to indirect sunlight; thrives on sunny kitchen sills.",
    watering: "Deep watering every 3 weeks; allow soil to dry completely between cycles.",
    soil_type: "Sandy, porous cactus and succulent soil mix.",
    temperature: "15°C - 35°C",
    care_instructions: [
      "Harvest outer mature leaves near the base for fresh organic aloe gel.",
      "Produces 'pups' (offshoots) around base that can be separated and repotted.",
      "Do not allow water to stand in the pot saucer."
    ],
    tags: ["medicinal", "herbal", "skincare", "succulent", "low-maintenance"],
    indoor_outdoor: "Both",
    pet_safe: false,
    difficulty_level: "Beginner",
    image_url: "/static/images/aloe_vera.jpg",
    average_rating: 4.9,
    reviews: [
      {
        review_id: "rev_108_1",
        customer_id: 6,
        customer_name: "Sneha Mukherjee",
        rating: 5,
        comment: "Fresh, healthy, and thick leaves with tons of soothing gel inside.",
        review_date: new Date("2026-08-07T14:10:00Z")
      },
      {
        review_id: "rev_108_2",
        customer_id: 10,
        customer_name: "Tanvi Joshi",
        rating: 4.8,
        comment: "Already produced two small baby plants in just a month!",
        review_date: new Date("2026-08-11T18:00:00Z")
      }
    ]
  },
  {
    product_id: 109,
    description: "Arabian Jasmine (Jasminum Sambac / Mogra) is a treasured flowering shrub famous for intensely fragrant, star-shaped pure white blossoms.",
    plant_type: "Fragrant Flowering Shrub",
    sunlight: "Full sun to partial sun (minimum 5-6 hours of direct sun for heavy blooming).",
    watering: "Keep soil evenly moist during warm flowering months; do not waterlog.",
    soil_type: "Rich organic garden soil enriched with vermicompost and cow manure.",
    temperature: "20°C - 35°C",
    care_instructions: [
      "Feed with phosphorus-rich organic fertilizer or bone meal monthly.",
      "Prune tips after flower cycle to stimulate fresh flowering wood.",
      "Ideal for balconies, terraces, and outdoor gardens."
    ],
    tags: ["fragrant", "mogra", "pooja", "balcony", "traditional-indian"],
    indoor_outdoor: "Outdoor",
    pet_safe: true,
    difficulty_level: "Moderate",
    flowering_season: "Spring, Summer, and Monsoon",
    image_url: "/static/images/mogra_jasmine.jpg",
    average_rating: 4.7,
    reviews: [
      {
        review_id: "rev_109_1",
        customer_id: 9,
        customer_name: "Manish Kapoor",
        rating: 4.7,
        comment: "The heavenly evening fragrance fills our entire terrace garden.",
        review_date: new Date("2026-08-10T15:00:00Z")
      }
    ]
  },
  {
    product_id: 110,
    description: "Bougainvillea Royal Pink is a show-stopping tropical flowering climber with vibrant magenta bracts that thrive in heat and full sunshine.",
    plant_type: "Flowering Climber",
    sunlight: "Intense full direct sunlight (at least 6 hours daily).",
    watering: "Drought tolerant; water thoroughly then allow soil to go nearly dry.",
    soil_type: "Light, well-draining garden soil with good gravel content.",
    temperature: "22°C - 40°C",
    care_instructions: [
      "Provides spectacular cascading flowers on balcony railings and trellises.",
      "Less water promotes more prolific flower bracts.",
      "Prune hard in late winter to shape and boost spring blooms."
    ],
    tags: ["heavy-bloomer", "sun-loving", "drought-hardy", "balcony-rail", "vibrant"],
    indoor_outdoor: "Outdoor",
    pet_safe: true,
    difficulty_level: "Easy",
    flowering_season: "Year-round in warm tropical climates",
    image_url: "/static/images/bougainvillea.jpg",
    average_rating: 4.8,
    reviews: [
      {
        review_id: "rev_110_1",
        customer_id: 10,
        customer_name: "Tanvi Joshi",
        rating: 4.8,
        comment: "Exploded with gorgeous pink bracts on our west-facing balcony.",
        review_date: new Date("2026-08-11T18:30:00Z")
      }
    ]
  },
  {
    product_id: 111,
    description: "Song of India (Dracaena Reflexa) is a decorative evergreen shrub featuring glossy spiraling green leaves edged in brilliant golden-lime borders.",
    plant_type: "Ornamental Foliage",
    sunlight: "Bright indirect to moderate light; tolerates partial outdoor shade.",
    watering: "Allow upper half of soil to dry before soaking.",
    soil_type: "Peat-rich, well-draining loam.",
    temperature: "18°C - 30°C",
    care_instructions: [
      "Rotate weekly to keep variegated foliage evenly colored.",
      "Wipe leaves to prevent pest infestation.",
      "Prune top cane to stimulate bushy branching."
    ],
    tags: ["variegated", "architectural", "patio", "air-purifier", "colorful"],
    indoor_outdoor: "Both",
    pet_safe: false,
    difficulty_level: "Easy",
    image_url: "/static/images/song_of_india.jpg",
    average_rating: 4.4,
    reviews: [
      {
        review_id: "rev_111_1",
        customer_id: 4,
        customer_name: "Ananya Iyer",
        rating: 4.4,
        comment: "The yellow and green variegated leaves brighten up my office corner.",
        review_date: new Date("2026-08-06T11:30:00Z")
      }
    ]
  },
  {
    product_id: 112,
    description: "Boston Fern (Nephrolepis Exaltata) features feathery, arching emerald fronds that add classic vintage elegance and act as a natural air humidifier.",
    plant_type: "Lush Fern",
    sunlight: "Filtered indirect light or morning sun; avoid direct harsh rays.",
    watering: "Keep soil consistently moist (never waterlogged); mist fronds frequently.",
    soil_type: "Peat moss rich, humus-packed potting mixture.",
    temperature: "16°C - 26°C",
    care_instructions: [
      "Thrives in humid environments like bathrooms or near kitchen sinks.",
      "100% pet-safe for dogs and cats.",
      "Place on a pebble humidity tray during dry weather."
    ],
    tags: ["pet-safe", "hanging-basket", "high-humidity", "bathroom-plant", "lush"],
    indoor_outdoor: "Both",
    pet_safe: true,
    difficulty_level: "Moderate",
    image_url: "/static/images/boston_fern.jpg",
    average_rating: 4.6,
    reviews: []
  },
  {
    product_id: 113,
    description: "Spider Plant (Chlorophytum Comosum) is one of the most resilient indoor plants with arching ribbon leaves and miniature plantlets cascading on long runners.",
    plant_type: "Air Purifying Foliage",
    sunlight: "Bright indirect to moderate shade.",
    watering: "Water well when the soil is dry to the touch.",
    soil_type: "Standard potting mix with good drainage.",
    temperature: "15°C - 28°C",
    care_instructions: [
      "Completely pet friendly and non-toxic.",
      "Produces 'spiderettes' that can be clipped and rooted in potting soil.",
      "Excellent choice for hanging macrame planters."
    ],
    tags: ["pet-safe", "spiderettes", "beginner", "hanging-plant", "air-cleaning"],
    indoor_outdoor: "Indoor",
    pet_safe: true,
    difficulty_level: "Beginner",
    image_url: "/static/images/spider_plant.jpg",
    average_rating: 4.9,
    reviews: []
  },
  {
    product_id: 114,
    description: "Heavy Duty Ergonomic Pruning Shears crafted with high-carbon SK5 steel blades, titanium coating, and shock-absorbing non-slip silicone handles.",
    plant_type: "Gardening Tool",
    sunlight: "N/A - Gardening Hardware",
    watering: "N/A - Clean and oil blades after use",
    soil_type: "N/A",
    temperature: "All Weather",
    care_instructions: [
      "Wipe clean after pruning sap-heavy branches.",
      "Apply machine oil to the pivot joint monthly.",
      "Engage safety lock mechanism when storing."
    ],
    tags: ["tool", "pruner", "gardening-equipment", "durable", "ergonomic"],
    indoor_outdoor: "Both",
    difficulty_level: "Easy",
    image_url: "/static/images/pruning_shears.jpg",
    average_rating: 4.8,
    reviews: [
      {
        review_id: "rev_114_1",
        customer_id: 7,
        customer_name: "Aditya Rao",
        rating: 4.8,
        comment: "Razor sharp! Effortlessly slices through thick rose canes and woody stems.",
        review_date: new Date("2026-08-08T16:00:00Z")
      }
    ]
  },
  {
    product_id: 115,
    description: "Enriched Organic Potting Soil Mix (5 Kg) formulated with aged coco peat, vermicompost, neem cake, perlite, and bio-fertilizers for maximum root aeration.",
    plant_type: "Gardening Substrate",
    sunlight: "Store in a cool, dry area away from direct sunlight.",
    watering: "Ready to use; pre-moistened with beneficial microbial inoculants.",
    soil_type: "Sterilized organic blend with optimal 6.5 pH balance.",
    temperature: "Room Temperature Storage",
    care_instructions: [
      "Ready to pot directly for indoor plants, herbs, and succulents.",
      "Enriched with neem cake to protect delicate roots from fungal gnats.",
      "Retains optimal moisture while preventing root rot."
    ],
    tags: ["organic-soil", "vermicompost", "coco-peat", "root-health", "fertilizer"],
    indoor_outdoor: "Both",
    difficulty_level: "Beginner",
    image_url: "/static/images/potting_soil.jpg",
    average_rating: 4.9,
    reviews: [
      {
        review_id: "rev_115_1",
        customer_id: 5,
        customer_name: "Vikram Deshmukh",
        rating: 5,
        comment: "My repotted Monsteras and Snake Plants are thriving! No fungus gnats at all.",
        review_date: new Date("2026-08-06T19:00:00Z")
      },
      {
        review_id: "rev_115_2",
        customer_id: 7,
        customer_name: "Aditya Rao",
        rating: 4.8,
        comment: "Rich, fluffy texture and retains just the right amount of water.",
        review_date: new Date("2026-08-08T16:30:00Z")
      }
    ]
  }
]);

print("Successfully seeded MongoDB database 'plantkart_nosql' with 15 plant detail documents and indexes.");
