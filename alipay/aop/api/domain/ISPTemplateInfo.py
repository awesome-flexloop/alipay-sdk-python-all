#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ISPTemplateInfo(AlipayModel):
    end_time: Optional[str] = None
    file_id: Optional[str] = None
    space_code: Optional[str] = None
    start_time: Optional[str] = None
    status_code: Optional[str] = None
    template_id: Optional[str] = None
    template_name: Optional[str] = None
