#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MetaData(AlipayModel):
    meta_data_code: Optional[str] = None
    meta_data_desc: Optional[str] = None
    meta_data_name: Optional[str] = None
    simple_value: Optional[str] = None
