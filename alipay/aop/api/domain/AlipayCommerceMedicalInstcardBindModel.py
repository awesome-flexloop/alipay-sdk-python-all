#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalInstcardBindModel(AlipayModel):
    city_code: Optional[str] = None
    extend_params: Optional[str] = None
    ins_code: Optional[str] = None
    return_url: Optional[str] = None
