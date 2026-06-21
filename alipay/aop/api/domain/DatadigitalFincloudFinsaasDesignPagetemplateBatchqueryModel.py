#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DatadigitalFincloudFinsaasDesignPagetemplateBatchqueryModel(AlipayModel):
    creator_id: Optional[str] = None
    creator_name: Optional[str] = None
    operation_task_type: Optional[str] = None
    page_name: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    status: Optional[str] = None
    tenant_code: Optional[str] = None
