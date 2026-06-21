#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCustomerJobworthInfoQueryModel(AlipayModel):
    back_url: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    cloud_resume_scene: Optional[str] = None
    company_certificate: Optional[str] = None
    conn_key: Optional[str] = None
    has_button: Optional[str] = None
    has_html: Optional[str] = None
    has_number: Optional[str] = None
    has_qr_code: Optional[str] = None
    industry_id: Optional[str] = None
    job_id: Optional[str] = None
    ka_visitor_id: Optional[str] = None
    open_id: Optional[str] = None
    user_id: Optional[str] = None
    user_name: Optional[str] = None
    visitor_name: Optional[str] = None
    visitor_type: Optional[str] = None
    visitor_url: Optional[str] = None
