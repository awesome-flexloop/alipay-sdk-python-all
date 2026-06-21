#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceYuntaskListQueryModel(AlipayModel):
    end_time: Optional[str] = None
    funder_id: Optional[str] = None
    funder_type: Optional[str] = None
    organizer_id: Optional[str] = None
    organizer_type: Optional[str] = None
    page: Optional[str] = None
    page_size: Optional[str] = None
    start_time: Optional[str] = None
    status: Optional[str] = None
    task_name: Optional[str] = None
    task_template_id: Optional[str] = None
