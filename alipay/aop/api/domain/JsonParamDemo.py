#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class JsonParamDemo(AlipayModel):
    array_param: Optional[str] = None
    bool_param: Optional[str] = None
    date_param: Optional[str] = None
    datetime: Optional[str] = None
    num_param: Optional[str] = None
    price: Optional[str] = None
