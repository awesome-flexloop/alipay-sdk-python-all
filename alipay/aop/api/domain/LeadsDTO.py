#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LeadsDTO(AlipayModel):
    bd_dept_name: Optional[str] = None
    bd_name: Optional[str] = None
    bd_work_no: Optional[str] = None
    crm_customer_id: Optional[str] = None
    crm_customer_name: Optional[str] = None
    deploy_type: Optional[str] = None
    deploy_type_str: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    id: Optional[str] = None
    lead_id: Optional[str] = None
    ob_sa_name: Optional[str] = None
    ob_sa_work_no: Optional[str] = None
    project_name: Optional[str] = None
    project_phase: Optional[str] = None
    project_phase_name: Optional[str] = None
    sign_probability: Optional[str] = None
    sign_probability_str: Optional[str] = None
