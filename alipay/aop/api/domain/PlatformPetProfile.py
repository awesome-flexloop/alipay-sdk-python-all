#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PetPhoto import PetPhoto
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PlatformPetProfile(AlipayModel):
    birthday: Optional[str] = None
    gender: Optional[str] = None
    nick: Optional[str] = None
    pet_id: Optional[str] = None
    photos: Optional[List[PetPhoto]] = None
    sterilization: Optional[str] = None
    type: Optional[str] = None
