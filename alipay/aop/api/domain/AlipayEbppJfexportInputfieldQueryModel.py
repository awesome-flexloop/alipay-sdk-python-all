#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppJfexportInputfieldQueryModel(AlipayModel):
    biz_type: Optional[str] = None
    charge_inst: Optional[str] = None
    extend_field: Optional[str] = None
    field_scene: Optional[str] = None
    sub_biz_type: Optional[str] = None
