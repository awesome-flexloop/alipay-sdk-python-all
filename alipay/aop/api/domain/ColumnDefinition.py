#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ColumnDefinition(AlipayModel):
    data_type: Optional[str] = None
    default_value: Optional[str] = None
    name: Optional[str] = None
    order: Optional[str] = None
    primary_key: Optional[str] = None
    required: Optional[str] = None
