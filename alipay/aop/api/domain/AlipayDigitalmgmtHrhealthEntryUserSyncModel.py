#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDigitalmgmtHrhealthEntryUserSyncModel(AlipayModel):
    agency_name: Optional[str] = None
    cert_genre: Optional[str] = None
    cert_no: Optional[str] = None
    city_name: Optional[str] = None
    data_key: Optional[str] = None
    form_no: Optional[str] = None
    package_name: Optional[str] = None
    report_link: Optional[str] = None
    reservation_status: Optional[str] = None
    reservation_time: Optional[str] = None
