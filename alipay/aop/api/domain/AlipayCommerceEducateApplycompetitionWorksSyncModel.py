#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateApplycompetitionWorksSyncModel(AlipayModel):
    apply_status: Optional[str] = None
    extend_info: Optional[str] = None
    file_type: Optional[str] = None
    files_url: Optional[str] = None
    participant_id: Optional[str] = None
    source_id: Optional[str] = None
