#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceCityfacilitatorIotbspFwjnfcSyncModel(AlipayModel):
    merchant_app_id: Optional[str] = None
    nfc_biz_tid: Optional[str] = None
    nfc_sn: Optional[str] = None
    open_id: Optional[str] = None
    params: Optional[str] = None
    pid: Optional[str] = None
    query_params: Optional[str] = None
    route_page: Optional[str] = None
    upper_biz_tid: Optional[str] = None
    upper_sn: Optional[str] = None
    url: Optional[str] = None
