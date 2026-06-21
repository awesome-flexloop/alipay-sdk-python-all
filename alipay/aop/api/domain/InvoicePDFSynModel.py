#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoicePDFSynModel(AlipayModel):
    apply_id: Optional[str] = None
    extend_fields: Optional[str] = None
    file_base: Optional[str] = None
    file_download_type: Optional[str] = None
    file_download_url: Optional[str] = None
    login_id: Optional[str] = None
    open_id: Optional[str] = None
    out_invoice_id: Optional[str] = None
    user_id: Optional[str] = None
    zip: Optional[str] = None
