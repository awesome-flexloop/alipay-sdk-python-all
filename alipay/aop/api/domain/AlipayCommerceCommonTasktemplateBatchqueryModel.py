#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceCommonTasktemplateBatchqueryModel(AlipayModel):
    end_time: Optional[str] = None
    funder_id: Optional[str] = None
    merchant_pid: Optional[str] = None
    organizer_id: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    start_time: Optional[str] = None
    status: Optional[str] = None
    task_name: Optional[str] = None
    task_template_ids: Optional[str] = None
