#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntdataassetsOdpsColumn(AlipayModel):
    column_name: Optional[str] = None
    column_type: Optional[str] = None
