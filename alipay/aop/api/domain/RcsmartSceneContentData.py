#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RcsmartAuditContent import RcsmartAuditContent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RcsmartSceneContentData(AlipayModel):
    audit_content_list: Optional[List[RcsmartAuditContent]] = None
    scene_code: Optional[str] = None
