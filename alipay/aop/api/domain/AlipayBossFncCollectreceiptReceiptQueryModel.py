#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CollectReceiptQueryOpenApiOrder import CollectReceiptQueryOpenApiOrder
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncCollectreceiptReceiptQueryModel(AlipayModel):
    collect_receipt_query_open_api_order: Optional[CollectReceiptQueryOpenApiOrder] = None
