#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceCodecheckRainyQueryModel(AlipayModel):
    boolean_a: Optional[str] = None
    boolean_b: Optional[str] = None
    diff_boolean_b: Optional[str] = None
    diff_num_c: Optional[str] = None
    diff_price_d: Optional[str] = None
    diff_string_a: Optional[str] = None
    num_a: Optional[str] = None
    num_b: Optional[str] = None
    price_a: Optional[str] = None
    price_b: Optional[str] = None
    string_a: Optional[str] = None
    string_b: Optional[str] = None
