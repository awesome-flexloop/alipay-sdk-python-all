#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPayAppPocketmoneyRedpacketBatchqueryModel(AlipayModel):
    red_pocket_out_nos: Optional[str] = None
    vendor_name: Optional[str] = None
