#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceMediaReportQueryModel(AlipayModel):
    ad_pos_id: Optional[str] = None
    application_id: Optional[str] = None
    end_date: Optional[str] = None
    m_pid: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    space_code: Optional[str] = None
    start_date: Optional[str] = None
    type: Optional[str] = None
