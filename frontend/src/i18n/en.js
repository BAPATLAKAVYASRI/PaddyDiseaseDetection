
export default {
  tag: 'Protect Your Rice Crops with Smart Disease Detection.',
  welcome: "Welcome! Let's check the health of your rice plants.",
  intro: 'Capture or upload a photo of your rice plant to identify possible diseases and learn how to protect your crop.',
  scan: 'Scan Your Plant',
  upload: 'Upload Plant Photo',
  home: 'Home',
  scanNav: 'Scan Plant',
  lang: 'Language',
  theme: 'Change theme',
  choose: 'Choose your language',
  frame: 'Place the rice leaf inside the frame.',
  capture: 'Capture',
  switch: 'Switch camera',
  retake: 'Retake',
  scanPlant: 'Scan Plant',
  scanning: 'Scanning your plant...',
  loading: 'Starting camera...',
  retry: 'Try again',
  ready: 'Photo ready to scan.',
  done: 'Result is ready.',
  demo: 'Demo result. No AI model is connected and your photo was not analysed.',
  detected: 'Detected Disease',
  confidence: 'Confidence',
  about: 'About this condition',
  symptoms: 'Visible symptoms',
  causes: 'Possible causes',
  prevention: 'Prevention',
  manage: 'Recommended management',
  again: 'Scan Another Plant',

  eDenied: 'Camera permission was denied. Allow it in your browser settings, or upload a photo.',
  eNone: 'No camera was found. Please upload a photo.',
  eCamera: 'The camera could not start. Close other camera apps and try again.',
  eFile: 'Please choose a valid image file.',
  eScan: 'Scan failed. Please try again.',

  d: {
    bacterial_leaf_blight: {
      name: 'Bacterial Leaf Blight',
      about: 'A bacterial disease caused by Xanthomonas oryzae pv. oryzae. It can damage rice leaves and reduce crop growth.',
      symptoms: [
        'Water-soaked streaks near leaf tips or edges',
        'Yellow to straw-coloured lesions extending along leaves',
        'Severely affected leaves may dry out',
        'Young plants may wilt in severe infections'
      ],
      causes: [
        'Infection by the bacterial pathogen',
        'Spread through infected plant material and field water',
        'Warm, humid and rainy conditions can favour disease development'
      ],
      prevention: [
        'Use healthy seed and resistant varieties where available',
        'Maintain field sanitation',
        'Avoid excessive nitrogen fertiliser',
        'Avoid injuring seedlings during transplanting'
      ],
      manage: [
        'Monitor the crop for spreading leaf symptoms',
        'Maintain balanced fertilisation and appropriate field drainage',
        'Remove infected crop residues where appropriate',
        'Seek advice from an agricultural officer for locally approved control measures'
      ]
    },

    bacterial_leaf_streak: {
      name: 'Bacterial Leaf Streak',
      about: 'A bacterial disease caused by Xanthomonas oryzae pv. oryzicola. It produces narrow streaks between the veins of rice leaves.',
      symptoms: [
        'Small, water-soaked linear streaks between leaf veins',
        'Streaks may become yellowish or light brown',
        'Lesions can appear translucent when held against light',
        'Severe infections may cause leaves to dry'
      ],
      causes: [
        'Infection by the bacterial pathogen',
        'Infected seed and plant residues can contribute to spread',
        'Warm and humid conditions may favour infection'
      ],
      prevention: [
        'Use healthy seed',
        'Choose resistant varieties where available',
        'Maintain field sanitation',
        'Use balanced fertiliser'
      ],
      manage: [
        'Inspect leaves for narrow streak-like lesions',
        'Remove infected crop residues after harvest',
        'Maintain suitable field drainage',
        'Consult an agricultural expert if symptoms spread'
      ]
    },

    bacterial_panicle_blight: {
      name: 'Bacterial Panicle Blight',
      about: 'A bacterial disease associated with organisms such as Burkholderia glumae. It can affect developing rice grains and reduce grain filling.',
      symptoms: [
        'Brown or discoloured areas on developing grains',
        'Panicles may remain upright instead of bending normally',
        'Some grains may become empty or poorly filled',
        'Affected portions of the panicle may dry or become discoloured'
      ],
      causes: [
        'Bacterial infection associated with seed and plant surfaces',
        'Warm and humid conditions can favour disease development',
        'High nitrogen levels may increase disease risk'
      ],
      prevention: [
        'Use healthy, disease-free seed',
        'Choose suitable varieties where resistance is available',
        'Avoid excessive nitrogen fertilisation',
        'Maintain good crop and field hygiene'
      ],
      manage: [
        'Inspect panicles during flowering and grain development',
        'Use healthy seed for the next planting season',
        'Remove heavily affected crop residues after harvest',
        'Seek expert confirmation because similar symptoms can have other causes'
      ]
    },

    blast: {
      name: 'Blast',
      about: 'A fungal disease caused by Magnaporthe oryzae. It can affect rice leaves, nodes and panicles at different growth stages.',
      symptoms: [
        'Spindle-shaped lesions with grey or whitish centres',
        'Brown or reddish margins around leaf lesions',
        'Lesions may enlarge and join together',
        'Neck infection can cause poor grain filling or damaged panicles'
      ],
      causes: [
        'Infection by the blast fungus',
        'High humidity and prolonged leaf wetness',
        'Excessive nitrogen fertilisation can favour disease development',
        'Infected crop residues can contribute to disease spread'
      ],
      prevention: [
        'Grow resistant varieties where available',
        'Use healthy seed',
        'Avoid excessive nitrogen fertilisation',
        'Maintain appropriate crop spacing and field sanitation'
      ],
      manage: [
        'Monitor leaves and panicles for characteristic lesions',
        'Maintain balanced fertiliser application',
        'Remove infected crop residues appropriately',
        'Consult an agricultural officer about locally recommended control measures'
      ]
    },

    brown_spot: {
      name: 'Brown Spot',
      about: 'A fungal disease caused by Bipolaris oryzae. It affects rice leaves and grains and can reduce crop yield.',
      symptoms: [
        'Oval brown spots with grey centres',
        'Yellowish halos may appear around spots',
        'Dark spots or discolouration on grains',
        'Severe infections can cause leaf drying'
      ],
      causes: [
        'Infection by Bipolaris oryzae',
        'Infected seed and crop residues',
        'Nutrient-deficient soil and environmental stress',
        'Warm, humid conditions and prolonged leaf wetness'
      ],
      prevention: [
        'Use healthy, treated seed',
        'Apply balanced fertiliser based on soil conditions',
        'Remove infected crop residues',
        'Grow suitable tolerant varieties where available'
      ],
      manage: [
        'Avoid nutrient and water stress in the field',
        'Test soil and correct nutrient deficiencies',
        'Monitor the spread of leaf and grain symptoms',
        'Ask an agricultural officer before using crop protection products'
      ]
    },

    dead_heart: {
      name: 'Dead Heart (Stem Borer Damage)',
      about: 'Dead heart is a rice crop damage symptom commonly associated with stem borer larvae feeding inside the stem. It is not a fungal or bacterial disease.',
      symptoms: [
        'Central shoot dries and turns brown',
        'Affected young tillers may be easily pulled out',
        'The central leaf may wither while surrounding leaves remain green',
        'Later damage may produce empty or poorly developed panicles'
      ],
      causes: [
        'Stem borer larvae feeding inside rice stems',
        'Egg masses and larvae developing on rice plants',
        'Poor monitoring can allow pest populations to increase'
      ],
      prevention: [
        'Monitor the field regularly for stem borer egg masses',
        'Maintain field sanitation',
        'Remove affected plant parts where appropriate',
        'Use locally recommended resistant or tolerant varieties'
      ],
      manage: [
        'Inspect affected tillers and check for stem borer damage',
        'Monitor pest populations and follow local economic threshold guidance',
        'Use integrated pest management practices',
        'Consult an agricultural officer before selecting pest control measures'
      ]
    },

    downy_mildew: {
      name: 'Downy Mildew',
      about: 'A relatively uncommon rice disease caused by the oomycete Sclerophthora macrospora. It can distort young plants and developing panicles.',
      symptoms: [
        'Yellowish or whitish spots on leaves',
        'Leaves may become twisted or distorted',
        'Infected plants may appear stunted',
        'Panicles may become malformed or fail to emerge normally'
      ],
      causes: [
        'Infection by Sclerophthora macrospora',
        'The pathogen can survive in infected plant material',
        'Moist environmental conditions can favour infection'
      ],
      prevention: [
        'Maintain field sanitation',
        'Remove severely affected plants where appropriate',
        'Avoid moving infected plant material between fields',
        'Use healthy planting material'
      ],
      manage: [
        'Inspect plants for unusual leaf and panicle distortion',
        'Seek expert confirmation because this disease is uncommon',
        'Remove affected plant material appropriately',
        'Follow local agricultural guidance for further management'
      ]
    },

    hispa: {
      name: 'Rice Hispa',
      about: 'Rice hispa is an insect pest caused by the beetle Dicladispa armigera. Adults scrape leaf surfaces while larvae mine inside leaves.',
      symptoms: [
        'White parallel streaks on leaf surfaces',
        'White patches along the length of leaves',
        'Blister-like mines near leaf tips',
        'Severe feeding can cause leaves to dry'
      ],
      causes: [
        'Feeding by adult rice hispa beetles',
        'Leaf mining by developing larvae',
        'Increasing pest populations can cause widespread leaf damage'
      ],
      prevention: [
        'Inspect leaves regularly for feeding marks and mines',
        'Maintain field and bund sanitation',
        'Remove heavily damaged leaves where appropriate',
        'Monitor pest populations throughout crop growth'
      ],
      manage: [
        'Collect and remove affected leaves when practical',
        'Monitor adult beetles and damaged plants',
        'Follow integrated pest management practices',
        'Consult an agricultural officer before using insecticides'
      ]
    },

    normal: {
      name: 'Healthy Rice Leaf',
      about: 'The model classified the uploaded leaf as normal, meaning it did not identify one of the ten trained disease or pest categories.',
      symptoms: [
        'No target disease symptoms identified by the model',
        'Leaf may appear generally green and intact'
      ],
      causes: [
        'No target disease or pest category was identified in the uploaded image'
      ],
      prevention: [
        'Use healthy seed and suitable rice varieties',
        'Maintain balanced nutrients and proper water management',
        'Inspect the crop regularly',
        'Maintain good field sanitation'
      ],
      manage: [
        'Continue routine crop monitoring',
        'Maintain recommended crop management practices',
        'Rescan if new symptoms appear',
        'Remember that a normal AI result does not guarantee that the entire plant is disease-free'
      ]
    },

    tungro: {
      name: 'Rice Tungro',
      about: 'A viral disease caused by rice tungro viruses and spread by green leafhoppers. It can cause stunting and reduce grain production.',
      symptoms: [
        'Yellow or orange-yellow leaf discolouration',
        'Stunted plant growth',
        'Reduced tillering',
        'Small or poorly filled panicles'
      ],
      causes: [
        'Infection by rice tungro viruses',
        'Transmission by infected green leafhoppers',
        'Presence of infected plants and susceptible varieties'
      ],
      prevention: [
        'Grow resistant or tolerant varieties where available',
        'Monitor green leafhopper populations',
        'Maintain field sanitation and remove volunteer rice plants',
        'Follow recommended planting schedules and coordinated planting practices'
      ],
      manage: [
        'Inspect the field for yellowing and stunted plants',
        'Remove infected plants where locally recommended',
        'Monitor and manage green leafhopper vectors using integrated pest management',
        'Seek advice from an agricultural officer for locally suitable measures'
      ]
    }
  }
}
