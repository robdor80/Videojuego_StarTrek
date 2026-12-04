"""Run the authorized I4 historical certification using the I3-002 MSI protocol."""
from run_i3_002_msi import main


if __name__ == "__main__":
    main(authorization="HOST-COMPAT-UD-03.03-I4-001",
         candidate="3d5c676672f46906f547f454eb858a934f0dd7e3",
         candidate_ref="refs/pull/51/head")
