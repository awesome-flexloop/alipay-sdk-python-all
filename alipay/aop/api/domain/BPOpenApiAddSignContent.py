#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BPOpenApiAddSignContent(AlipayModel):
    additional_lines: Optional[str] = None
    assignee: Optional[str] = None
    assignee_work_no: Optional[str] = None
    deal_actions: Optional[str] = None
    deal_url: Optional[str] = None
    detail_url: Optional[str] = None
    display_name: Optional[str] = None
