#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantNetworkNodeBatchqueryModel(AlipayModel):
    network_type: Optional[str] = None
    page_size: Optional[str] = None
    parent_merchant_node_id: Optional[str] = None
    root_id: Optional[str] = None
    start_row: Optional[str] = None
