#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VerifyResultInfo(AlipayModel):
    button_jump_url: Optional[str] = None
    button_text: Optional[str] = None
    main_title: Optional[str] = None
    memo: Optional[str] = None
    scene_code: Optional[str] = None
    scene_desc: Optional[str] = None
    status: Optional[str] = None
    sub_title: Optional[str] = None
    verify_issue_desc: Optional[str] = None
    verify_issue_type: Optional[str] = None
