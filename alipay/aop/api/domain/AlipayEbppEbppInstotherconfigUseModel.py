#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppEbppInstotherconfigUseModel(AlipayModel):
    biz_type: Optional[str] = None
    charge_inst: Optional[str] = None
    chargeoff_inst: Optional[str] = None
    config_type: Optional[str] = None
    content: Optional[str] = None
    current_page: Optional[str] = None
    id: Optional[str] = None
    operate_type: Optional[str] = None
    page_size: Optional[str] = None
    status: Optional[str] = None
    sub_biz_type: Optional[str] = None
