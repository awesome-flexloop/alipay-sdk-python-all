#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AttributeBean(AlipayModel):
    attribute_name: Optional[str] = None
    attribute_value: Optional[str] = None
    attribute_value_list: Optional[str] = None
