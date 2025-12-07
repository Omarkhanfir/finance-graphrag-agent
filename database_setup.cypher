CREATE 
  (c1:Company {name: "TechNova", ticker: "TNV", revenue: "50M", description: "A leading provider of AI-driven financial analytics tools for hedge funds and banks."}),
  (c2:Company {name: "GreenEnergy Corp", ticker: "GEC", revenue: "120M", description: "Sustainable energy solutions focusing on solar panel efficiency and battery storage."}),
  (c3:Company {name: "MediCare Plus", ticker: "MCP", revenue: "85M", description: "Healthcare platform connecting patients with remote doctors via secure video calls."}),
  (c4:Company {name: "FinSecure", ticker: "FSC", revenue: "30M", description: "Cybersecurity firm specializing in banking infrastructure and fraud detection systems."}),

  (p1:Person {name: "Alice Thorton"}),
  (p2:Person {name: "Bob Rivers"}),
  (p3:Person {name: "Charlie Wu"}),

  (p1)-[:IS_CEO_OF]->(c1),
  (p2)-[:IS_CEO_OF]->(c2),
  (p2)-[:BOARD_MEMBER_OF]->(c3),
  (p3)-[:INVESTED_IN {amount: "1M"}]->(c1),
  (p3)-[:INVESTED_IN {amount: "500k"}]->(c4),
  (p3)-[:IS_CEO_OF]->(c4),
  (c1)-[:PARTNERED_WITH]->(c4)