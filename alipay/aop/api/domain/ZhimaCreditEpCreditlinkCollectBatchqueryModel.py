#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpCreditlinkCollectBatchqueryModel(AlipayModel):
    data_type: Optional[str] = None
    ep_cert_no: Optional[str] = None
    merchant_request_id: Optional[str] = None
    page_number: Optional[str] = None
