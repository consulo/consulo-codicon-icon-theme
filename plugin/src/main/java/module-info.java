import org.jspecify.annotations.NullMarked;

/**
 * @author VISTALL
 * @since 2026-12-04
 */
@NullMarked
module consulo.codicon.icon.theme {
    requires consulo.localize.api;
    requires consulo.ui.api;

    provides consulo.ui.image.IconLibraryDescriptor with
        consulo.codicon.theme.impl.CodiconLightIconLibraryDescriptor,
        consulo.codicon.theme.impl.CodiconDarkIconLibraryDescriptor;
}
