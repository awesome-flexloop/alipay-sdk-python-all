#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OperationTaskDTO import OperationTaskDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PageInfoDTO(AlipayModel):
    code: Optional[str] = None
    creator_id: Optional[str] = None
    creator_name: Optional[str] = None
    current_version: Optional[str] = None
    edit_version: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_create_code: Optional[str] = None
    gmt_modified: Optional[str] = None
    id: Optional[str] = None
    modifier_id: Optional[str] = None
    modifier_name: Optional[str] = None
    name: Optional[str] = None
    operation_task: Optional[OperationTaskDTO] = None
    operation_task_id: Optional[str] = None
    page_template_type: Optional[str] = None
    peiqi_status: Optional[str] = None
    promo_benefit_code: Optional[str] = None
    reject_reason: Optional[str] = None
    render_url: Optional[str] = None
    run_version: Optional[str] = None
    status: Optional[str] = None
    template_code: Optional[str] = None
    template_params: Optional[str] = None
    tenant_code: Optional[str] = None
