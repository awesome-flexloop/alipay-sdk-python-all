#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ArInvoiceReturnOrderDetailOpenApiResponse import ArInvoiceReturnOrderDetailOpenApiResponse
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ArInvoiceReturnOrderOpenApiResponse(AlipayModel):
    ar_invoice_return_order_details: Optional[List[ArInvoiceReturnOrderDetailOpenApiResponse]] = None
    creator: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    inst_id: Optional[str] = None
    ip_id: Optional[str] = None
    ip_role_id: Optional[str] = None
    last_moder: Optional[str] = None
    memo: Optional[str] = None
    modified_item: Optional[str] = None
    order_channel: Optional[str] = None
    order_no: Optional[str] = None
    order_status: Optional[str] = None
    order_type: Optional[str] = None
    process_instance_id: Optional[str] = None
    re_invoice: Optional[str] = None
    reject_reason: Optional[str] = None
    return_reason_type: Optional[str] = None
    tracking_no: Optional[str] = None
