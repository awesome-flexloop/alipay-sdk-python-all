#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ImageTemplateData import ImageTemplateData
from alipay.aop.api.domain.LinksTemplateData import LinksTemplateData
from alipay.aop.api.domain.MiniAppTemplateData import MiniAppTemplateData
from alipay.aop.api.domain.TextTemplateData import TextTemplateData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialBaseBcClustermsgSendModel(AlipayModel):
    at_all: Optional[str] = None
    biz_id: Optional[str] = None
    cluster_ids: Optional[str] = None
    image_template_data: Optional[ImageTemplateData] = None
    links_template_data: Optional[LinksTemplateData] = None
    miniapp_template_data: Optional[MiniAppTemplateData] = None
    msg_name: Optional[str] = None
    operate_business_id: Optional[str] = None
    template_code: Optional[str] = None
    tenant_id: Optional[str] = None
    text_template_data: Optional[TextTemplateData] = None
