#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SiteSelectionTask(AlipayModel):
    create_time: Optional[str] = None
    download_url: Optional[str] = None
    finish_time: Optional[str] = None
    status: Optional[str] = None
    task_id: Optional[str] = None
    template_code: Optional[str] = None
