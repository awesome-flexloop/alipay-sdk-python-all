#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MediaReportDetail(AlipayModel):
    ad_pos_id: Optional[str] = None
    ad_pos_name: Optional[str] = None
    ad_pos_type: Optional[str] = None
    ad_pos_type_name: Optional[str] = None
    app_name: Optional[str] = None
    application_id: Optional[str] = None
    click: Optional[str] = None
    click_rate: Optional[str] = None
    component_exposure: Optional[str] = None
    cpm: Optional[str] = None
    date: Optional[str] = None
    es_income: Optional[str] = None
    exposure: Optional[str] = None
    space_code_list: Optional[str] = None
