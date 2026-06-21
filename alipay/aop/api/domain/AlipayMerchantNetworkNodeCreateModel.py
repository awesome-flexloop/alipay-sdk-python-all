#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantNetworkNodeCreateModel(AlipayModel):
    biz_info: Optional[str] = None
    merchant_node_id: Optional[str] = None
    merchant_node_name: Optional[str] = None
    network_type: Optional[str] = None
    node_biz_type: Optional[str] = None
    parent_merchant_node_id: Optional[str] = None
    root_id: Optional[str] = None
