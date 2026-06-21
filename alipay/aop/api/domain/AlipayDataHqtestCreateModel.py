#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataHqtestCreateModel(AlipayModel):
    bool: Optional[str] = None
    bool_arr: Optional[str] = None
    date: Optional[str] = None
    date_arr: Optional[str] = None
    test: Optional[str] = None
    total: Optional[str] = None
