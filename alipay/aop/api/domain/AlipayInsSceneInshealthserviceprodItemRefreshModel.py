#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneInshealthserviceprodItemRefreshModel(AlipayModel):
    ant_ser_prod_no: Optional[str] = None
    merchant_item_code: Optional[str] = None
    refresh_type: Optional[str] = None
