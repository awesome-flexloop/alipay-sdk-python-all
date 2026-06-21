#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PetProfile import PetProfile
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PetProfiles(AlipayModel):
    pet_profile_list: Optional[List[PetProfile]] = None
    pet_type: Optional[str] = None
