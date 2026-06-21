#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IndirectBenefitPersonInfo(AlipayModel):
    card_back_img: Optional[str] = None
    card_front_img: Optional[str] = None
    card_no: Optional[str] = None
    card_type: Optional[str] = None
    effect_time: Optional[str] = None
    expire_time: Optional[str] = None
    person_name: Optional[str] = None
