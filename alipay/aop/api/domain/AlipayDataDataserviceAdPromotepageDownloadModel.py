#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceAdPromotepageDownloadModel(AlipayModel):
    biz_token: Optional[str] = None
    end_date: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    principal_tag: Optional[str] = None
    promote_page_id: Optional[str] = None
    start_date: Optional[str] = None
