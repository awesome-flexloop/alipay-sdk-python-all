#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Attachment import Attachment
from alipay.aop.api.domain.ConfigInfoBean import ConfigInfoBean
from alipay.aop.api.domain.TemplateInfoBean import TemplateInfoBean
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoContractSignflowsCreateModel(AlipayModel):
    attachments: Optional[List[Attachment]] = None
    business_scene: Optional[str] = None
    config_info: Optional[ConfigInfoBean] = None
    template_infos: Optional[List[TemplateInfoBean]] = None
