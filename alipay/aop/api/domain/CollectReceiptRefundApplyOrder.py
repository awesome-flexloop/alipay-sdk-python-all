#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AttachmentFile import AttachmentFile
from alipay.aop.api.domain.MapTypeParam import MapTypeParam
from alipay.aop.api.domain.MultiCurrencyMoneyOpenApi import MultiCurrencyMoneyOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CollectReceiptRefundApplyOrder(AlipayModel):
    attachment_file_list: Optional[List[AttachmentFile]] = None
    business_scene: Optional[str] = None
    channel: Optional[str] = None
    idempotent_no: Optional[str] = None
    memo: Optional[str] = None
    need_audit: Optional[str] = None
    operator: Optional[str] = None
    operator_id: Optional[str] = None
    operator_staff_no: Optional[str] = None
    receipt_no: Optional[str] = None
    refund_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    refund_payee_account_name: Optional[str] = None
    refund_payee_account_no: Optional[str] = None
    refund_payee_ext_inf: Optional[MapTypeParam] = None
