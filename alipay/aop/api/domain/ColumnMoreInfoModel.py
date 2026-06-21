#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ColumnMoreInfoModel(AlipayModel):
    descs: Optional[str] = None
    params: Optional[str] = None
    title: Optional[str] = None
    url: Optional[str] = None
