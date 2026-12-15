require_relative "lib/crawlora/hemmings/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-hemmings"
  spec.version = Crawlora::Hemmings::VERSION
  spec.summary = "Hemmings API client for Crawlora (25 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Hemmings API. Access collector vehicle classifieds, auctions, parts, price guides, dealers, and events. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=hemmings-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-hemmings", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-hemmings/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
