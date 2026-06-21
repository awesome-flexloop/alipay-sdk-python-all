#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceFileSyncRetryModel(AlipayModel):
    einv_code: Optional[str] = None
    einv_no: Optional[str] = None
    file_url: Optional[str] = None
    is_url_replace: Optional[str] = None
    m_short_name: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    user_id: Optional[str] = None
