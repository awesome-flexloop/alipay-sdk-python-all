#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InsAddressee import InsAddressee
from alipay.aop.api.domain.InsInvoiceApplyItem import InsInvoiceApplyItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneInvoiceApplyModel(AlipayModel):
    delivery_type: Optional[str] = None
    invoice_addressee: Optional[InsAddressee] = None
    invoice_apply_item: Optional[InsInvoiceApplyItem] = None
    invoice_date: Optional[str] = None
    invoice_title: Optional[str] = None
    invoice_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_request_no: Optional[str] = None
