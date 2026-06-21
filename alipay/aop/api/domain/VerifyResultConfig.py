#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VerifyResultConfig(AlipayModel):
    button_jump_url: Optional[str] = None
    button_text: Optional[str] = None
    main_title: Optional[str] = None
    sub_title: Optional[str] = None
    verify_issue_type: Optional[str] = None
