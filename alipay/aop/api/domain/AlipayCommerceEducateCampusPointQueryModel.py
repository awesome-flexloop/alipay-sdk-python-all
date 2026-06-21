#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateCampusPointQueryModel(AlipayModel):
    city_code: Optional[str] = None
    key_word: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
