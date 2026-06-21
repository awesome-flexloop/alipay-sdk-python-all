#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PetPhoto import PetPhoto
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsScenePetprofilePlatformprofileCreateModel(AlipayModel):
    birthday: Optional[str] = None
    gender: Optional[str] = None
    nick: Optional[str] = None
    out_biz_no: Optional[str] = None
    photos: Optional[List[PetPhoto]] = None
    sterilization: Optional[str] = None
    type: Optional[str] = None
