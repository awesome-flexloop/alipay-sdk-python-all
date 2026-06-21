#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantNetworkRelationQueryModel(AlipayModel):
    merchant_node_id: Optional[str] = None
    network_type: Optional[str] = None
    parent_merchant_node_id: Optional[str] = None
    root_id: Optional[str] = None
