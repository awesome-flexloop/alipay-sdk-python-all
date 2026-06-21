#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalLargermodelContentQueryModel(AlipayModel):
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    city_code: Optional[str] = None
    city_name: Optional[str] = None
    insured_city_code: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    open_id: Optional[str] = None
    org_id: Optional[str] = None
    out_user_id: Optional[str] = None
    out_user_type: Optional[str] = None
    page_id: Optional[str] = None
    query_stage: Optional[str] = None
    scene_code: Optional[str] = None
    username: Optional[str] = None
