#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppOrdermanagerCertificateuseQueryModel(AlipayModel):
    a_store_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    store_id: Optional[str] = None
    write_off_end: Optional[str] = None
    write_off_shop_ids: Optional[str] = None
    write_off_start: Optional[str] = None
    write_off_status: Optional[str] = None
