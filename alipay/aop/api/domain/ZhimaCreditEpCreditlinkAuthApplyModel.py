#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TaxReceiptOnceInfo import TaxReceiptOnceInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpCreditlinkAuthApplyModel(AlipayModel):
    auth_callback_path: Optional[str] = None
    auth_merchant_id: Optional[str] = None
    auth_notify_path: Optional[str] = None
    certification_type: Optional[str] = None
    cognizant_cert_no: Optional[str] = None
    cognizant_name: Optional[str] = None
    data_type: Optional[str] = None
    ep_cert_no: Optional[str] = None
    ep_name: Optional[str] = None
    link_type: Optional[str] = None
    merchant_context: Optional[str] = None
    merchant_request_id: Optional[str] = None
    tax_receipt_once_info: Optional[TaxReceiptOnceInfo] = None
