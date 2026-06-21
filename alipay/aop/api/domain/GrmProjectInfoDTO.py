#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Deliverable import Deliverable
from alipay.aop.api.domain.ProjectTimeTable import ProjectTimeTable
from alipay.aop.api.domain.Workload import Workload
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GrmProjectInfoDTO(AlipayModel):
    attachments_url: Optional[str] = None
    continue_project_code: Optional[str] = None
    create: Optional[str] = None
    create_name: Optional[str] = None
    critical_deliverable: Optional[List[Deliverable]] = None
    description: Optional[str] = None
    end_date: Optional[str] = None
    owner: Optional[str] = None
    owner_name: Optional[str] = None
    pm: Optional[str] = None
    pm_name: Optional[str] = None
    pr_emp_id: Optional[str] = None
    pr_emp_name: Optional[str] = None
    project_code: Optional[str] = None
    project_detail_url: Optional[str] = None
    project_name: Optional[str] = None
    project_pay: Optional[str] = None
    project_time_sheet: Optional[List[ProjectTimeTable]] = None
    project_type: Optional[str] = None
    project_workload: Optional[List[Workload]] = None
    service_location: Optional[str] = None
    settlement_formula_code: Optional[str] = None
    settlement_formula_name: Optional[str] = None
    sla_view_info: Optional[str] = None
    start_date: Optional[str] = None
    total_amount: Optional[str] = None
    usage_code: Optional[str] = None
