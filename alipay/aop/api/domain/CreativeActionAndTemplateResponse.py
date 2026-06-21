#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CreativeTemplateResp import CreativeTemplateResp
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreativeActionAndTemplateResponse(AlipayModel):
    action_type_list: Optional[str] = None
    creative_template_resp: Optional[CreativeTemplateResp] = None
