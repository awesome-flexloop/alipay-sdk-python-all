#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceEmailOriginalinfoUploadModel(AlipayModel):
    email_address: Optional[str] = None
    email_header: Optional[str] = None
    email_subject: Optional[str] = None
    eml_file_download_url: Optional[str] = None
    out_email_id: Optional[str] = None
    parse_fail_reason: Optional[str] = None
    parse_tag: Optional[str] = None
    receive_date: Optional[str] = None
