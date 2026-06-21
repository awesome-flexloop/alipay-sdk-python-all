#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Attachment import Attachment
from alipay.aop.api.domain.ConfigInfo import ConfigInfo
from alipay.aop.api.domain.TemplateInfo import TemplateInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoSignFlowCreateModel(AlipayModel):
    attachments: Optional[List[Attachment]] = None
    business_scene: Optional[str] = None
    config_info: Optional[ConfigInfo] = None
    template_infos: Optional[List[TemplateInfo]] = None
