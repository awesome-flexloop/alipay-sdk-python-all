#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceIsresourceapiBizuserQuitModel(AlipayModel):
    biz_user_id: Optional[str] = None
    product_id: Optional[str] = None
    tnt_inst_id: Optional[str] = None
    user_id: Optional[str] = None
