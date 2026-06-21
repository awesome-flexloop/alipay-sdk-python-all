#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantNetworkNodeModifyModel(AlipayModel):
    merchant_node_id: Optional[str] = None
    merchant_node_name: Optional[str] = None
    network_type: Optional[str] = None
    root_id: Optional[str] = None
