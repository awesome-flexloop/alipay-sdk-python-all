#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CollectReceiptRefundApplyOrder import CollectReceiptRefundApplyOrder
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncGfsettleprodCollectreceiptRefundModel(AlipayModel):
    collect_receipt_refund_apply_order: Optional[CollectReceiptRefundApplyOrder] = None
