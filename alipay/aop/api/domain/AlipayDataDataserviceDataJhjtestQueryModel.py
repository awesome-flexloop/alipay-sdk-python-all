#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PublicComplex import PublicComplex
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceDataJhjtestQueryModel(AlipayModel):
    inner: Optional[str] = None
    input_a: Optional[str] = None
    input_b: Optional[str] = None
    input_c: Optional[str] = None
    input_c_yincang: Optional[str] = None
    input_complex_a: Optional[PublicComplex] = None
    input_d: Optional[str] = None
    input_e: Optional[str] = None
    open_id: Optional[str] = None
    uid: Optional[str] = None
