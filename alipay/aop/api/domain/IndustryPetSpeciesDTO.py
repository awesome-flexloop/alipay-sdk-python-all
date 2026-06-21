#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IndustryPetSpeciesDTO(AlipayModel):
    pet_species: Optional[str] = None
    pet_species_code: Optional[str] = None
    pet_type: Optional[str] = None
