#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OperateContext import OperateContext
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiRetailWmsOutboundorderBatchqueryModel(AlipayModel):
    operate_context: Optional[OperateContext] = None
    out_biz_no_list: Optional[str] = None
    outbound_order_id_list: Optional[str] = None
