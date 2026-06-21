#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SignedFileInfo import SignedFileInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SignTaskFileResult(AlipayModel):
    biz_id: Optional[str] = None
    biz_info: Optional[str] = None
    signed_file_list: Optional[List[SignedFileInfo]] = None
    status: Optional[str] = None
    task_id: Optional[str] = None
